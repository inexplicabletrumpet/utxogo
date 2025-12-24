#!/usr/bin/env python3
"""
UTXOGO - UTXO Finder & Spender
Locate and spend UTXOs by private key and block range
Multi-API Support: Bitails, WhatsOnChain, JungleBus
"""

import sys
import argparse
import requests
import time
from datetime import datetime
from typing import List, Dict, Optional

try:
    from bitsv import PrivateKey, TxInput, TxOutput
    from bitsv.network.services import BitIndex3API
except ImportError:
    print("Error: bitsv library not installed. Install with: pip install bitsv")
    sys.exit(1)

try:
    from api_manager import APIManager
except ImportError:
    print("Error: api_manager.py not found in the same directory")
    print("Please ensure api_manager.py is present")
    sys.exit(1)


class BSVUTXOManager:
    """BSV UTXO finder and spender with multi-API support"""
    
    GENESIS_DATE = datetime(2009, 1, 3, 18, 15, 5)
    BLOCKS_PER_DAY = 144
    
    def __init__(self, private_key_wif: str, api_provider: str = 'bitails', fallback: bool = True):
        """
        Initialize with a WIF private key and API provider
        
        Args:
            private_key_wif: Private key in WIF format
            api_provider: API provider ('bitails', 'whatsonchain', 'junglebus')
            fallback: Enable automatic fallback to other providers
        """
        try:
            self.private_key = PrivateKey(private_key_wif)
            self.address = self.private_key.address
            print(f"✓ Derived address: {self.address}")
        except Exception as e:
            raise ValueError(f"Invalid private key: {e}")
        
        # Initialize API manager
        self.api = APIManager(provider=api_provider, fallback=fallback)
    
    def date_to_block_height(self, date: datetime) -> int:
        """Convert date to approximate block height"""
        days_diff = (date - self.GENESIS_DATE).total_seconds() / 86400
        return int(days_diff * self.BLOCKS_PER_DAY)
    
    def fetch_address_history(self, limit: int = 1000) -> List[Dict]:
        """Fetch transaction history for the address"""
        print(f"Fetching address history from {self.api.get_current_provider()}...")
        return self.api.get_address_history(self.address, limit)
    
    def fetch_transaction_details(self, txid: str) -> Dict:
        """Fetch detailed transaction information"""
        return self.api.get_transaction(txid)
    
    def fetch_raw_transaction(self, txid: str) -> str:
        """Fetch raw transaction hex - provider specific"""
        # This method is kept for compatibility but may not work with all providers
        try:
            # Bitails-specific endpoint
            if self.api.primary_provider == 'bitails':
                url = f"https://api.bitails.io/download/tx/{txid}/hex"
                response = requests.get(url)
                response.raise_for_status()
                data = response.json()
                return data.get('hex', '')
        except:
            pass
        return ''
    
    def find_utxos(
        self,
        start_block: Optional[int] = None,
        end_block: Optional[int] = None,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        unspent_only: bool = False
    ) -> List[Dict]:
        """Find UTXOs for the address within the specified range"""
        
        # Convert dates to block heights if provided
        if start_date:
            start_block = self.date_to_block_height(start_date)
            print(f"Start date {start_date.date()} → Block ~{start_block}")
        
        if end_date:
            end_block = self.date_to_block_height(end_date)
            print(f"End date {end_date.date()} → Block ~{end_block}")
        
        # Fetch address history
        history = self.fetch_address_history()
        print(f"✓ Found {len(history)} transactions in address history")
        
        # Filter by block range
        if start_block or end_block:
            filtered = []
            for item in history:
                block_height = item.get('height', 0)
                if start_block and block_height < start_block:
                    continue
                if end_block and block_height > end_block:
                    continue
                filtered.append(item)
            history = filtered
            print(f"✓ Filtered to {len(history)} transactions in block range")
        
        # Fetch detailed UTXO information
        utxos = []
        print(f"\nFetching transaction details...")
        
        for i, item in enumerate(history, 1):
            if i % 10 == 0:
                print(f"  Processing transaction {i}/{len(history)}...")
            
            try:
                tx_data = self.fetch_transaction_details(item['txid'])
                
                # Find outputs belonging to our address
                for vout, output in enumerate(tx_data.get('outputs', [])):
                    if output.get('address') == self.address:
                        spent = output.get('spent', False)
                        
                        # Skip spent if only looking for unspent
                        if unspent_only and spent:
                            continue
                        
                        utxos.append({
                            'txid': item['txid'],
                            'vout': vout,
                            'amount': output['value'] / 100000000,
                            'satoshis': output['value'],
                            'block_height': item['height'],
                            'block_time': item['time'],
                            'spent': spent,
                            'script_pubkey': output.get('scriptPubKey', '')
                        })
                
                time.sleep(0.1)
                
            except Exception as e:
                print(f"  Warning: Could not fetch details for {item['txid']}: {e}")
                continue
        
        return utxos
    
    def create_transaction(
        self, 
        utxos_to_spend: List[Dict], 
        recipient_address: str, 
        change_address: Optional[str] = None,
        fee_per_kb: int = 500
    ) -> str:
        """
        Create a transaction spending the specified UTXOs
        
        Args:
            utxos_to_spend: List of UTXO dicts to spend
            recipient_address: Destination address
            change_address: Address for change (defaults to source address)
            fee_per_kb: Fee in satoshis per kilobyte
        
        Returns:
            Raw transaction hex
        """
        if not change_address:
            change_address = self.address
        
        # Calculate total input amount
        total_input = sum(utxo['satoshis'] for utxo in utxos_to_spend)
        
        # Estimate transaction size (rough estimate)
        # Each input ~148 bytes, each output ~34 bytes, overhead ~10 bytes
        estimated_size = (len(utxos_to_spend) * 148) + (2 * 34) + 10
        estimated_fee = int((estimated_size / 1000) * fee_per_kb)
        
        # Calculate output amount (leave room for fee)
        output_amount = total_input - estimated_fee
        
        if output_amount <= 0:
            raise ValueError(f"Insufficient funds. Total: {total_input} sats, Fee: {estimated_fee} sats")
        
        print(f"\nTransaction Summary:")
        print(f"  Total Input: {total_input:,} satoshis ({total_input/100000000:.8f} BSV)")
        print(f"  Estimated Fee: {estimated_fee:,} satoshis ({estimated_fee/100000000:.8f} BSV)")
        print(f"  Output Amount: {output_amount:,} satoshis ({output_amount/100000000:.8f} BSV)")
        print(f"  Estimated Size: {estimated_size} bytes")
        
        # Create transaction using bitsv
        unspents = []
        for utxo in utxos_to_spend:
            unspents.append({
                'txid': utxo['txid'],
                'vout': utxo['vout'],
                'amount': utxo['satoshis'],
                'confirmations': 1  # Assume confirmed
            })
        
        # Set unspents on the private key object
        self.private_key.unspents = unspents
        
        # Create outputs
        outputs = [(recipient_address, output_amount, 'satoshi')]
        
        # Create and sign transaction
        try:
            tx_hex = self.private_key.create_transaction(
                outputs,
                fee=estimated_fee,
                leftover=change_address,
                combine=True,
                message=None,
                unspents=unspents
            )
            
            return tx_hex
        except Exception as e:
            raise Exception(f"Failed to create transaction: {e}")
    
    def broadcast_transaction(self, tx_hex: str) -> str:
        """
        Broadcast a raw transaction to the network
        
        Args:
            tx_hex: Raw transaction in hex format
        
        Returns:
            Transaction ID if successful
        """
        print(f"\nBroadcasting transaction via {self.api.get_current_provider()}...")
        txid = self.api.broadcast_transaction(tx_hex)
        
        print(f"✓ Transaction broadcast successful!")
        print(f"  TxID: {txid}")
        
        # Try to provide explorer link based on provider
        if self.api.primary_provider == 'bitails':
            print(f"  Explorer: https://bitails.io/tx/{txid}")
        elif self.api.primary_provider == 'whatsonchain':
            print(f"  Explorer: https://whatsonchain.com/tx/{txid}")
        else:
            print(f"  Bitails Explorer: https://bitails.io/tx/{txid}")
            print(f"  WhatsOnChain: https://whatsonchain.com/tx/{txid}")
        
        return txid
    
    def spend_utxos(
        self,
        utxos: List[Dict],
        recipient_address: str,
        change_address: Optional[str] = None,
        dry_run: bool = False
    ) -> Optional[str]:
        """
        Spend the specified UTXOs
        
        Args:
            utxos: List of UTXOs to spend
            recipient_address: Where to send the funds
            change_address: Where to send change (default: source address)
            dry_run: If True, only create transaction without broadcasting
        
        Returns:
            Transaction ID if broadcast, or None if dry run
        """
        if not utxos:
            print("No UTXOs to spend")
            return None
        
        # Filter only unspent
        unspent = [u for u in utxos if not u['spent']]
        if not unspent:
            print("All UTXOs are already spent")
            return None
        
        print(f"\nPreparing to spend {len(unspent)} UTXOs...")
        
        # Create transaction
        tx_hex = self.create_transaction(
            unspent,
            recipient_address,
            change_address
        )
        
        print(f"\nTransaction created successfully!")
        print(f"Raw transaction hex: {tx_hex[:100]}...")
        
        if dry_run:
            print("\n⚠️  DRY RUN MODE - Transaction NOT broadcast")
            return None
        
        # Confirm before broadcasting
        confirm = input("\nBroadcast this transaction? (yes/no): ")
        if confirm.lower() != 'yes':
            print("Transaction cancelled")
            return None
        
        # Broadcast
        txid = self.broadcast_transaction(tx_hex)
        return txid
    
    def print_summary(self, utxos: List[Dict]):
        """Print summary of UTXOs found"""
        print("\n" + "="*80)
        print("UTXO SEARCH RESULTS")
        print("="*80)
        
        total_amount = sum(utxo['amount'] for utxo in utxos)
        unspent = [u for u in utxos if not u['spent']]
        spent = [u for u in utxos if u['spent']]
        
        print(f"\nAddress: {self.address}")
        print(f"Total UTXOs found: {len(utxos)}")
        print(f"  - Unspent: {len(unspent)}")
        print(f"  - Spent: {len(spent)}")
        print(f"Total amount: {total_amount:.8f} BSV")
        
        if unspent:
            unspent_amount = sum(u['amount'] for u in unspent)
            print(f"Spendable amount: {unspent_amount:.8f} BSV")
    
    def print_utxos(self, utxos: List[Dict], show_spent: bool = True):
        """Print detailed UTXO information"""
        if not utxos:
            print("\nNo UTXOs found.")
            return
        
        utxos_sorted = sorted(utxos, key=lambda x: x['block_height'], reverse=True)
        
        for utxo in utxos_sorted:
            if not show_spent and utxo['spent']:
                continue
            
            status = "SPENT" if utxo['spent'] else "UNSPENT"
            date = datetime.fromtimestamp(utxo['block_time']).strftime('%Y-%m-%d %H:%M:%S')
            
            print(f"\n{'-'*80}")
            print(f"Status: {status}")
            print(f"Amount: {utxo['amount']:.8f} BSV ({utxo['satoshis']:,} sats)")
            print(f"TxID: {utxo['txid']}")
            print(f"Output: {utxo['vout']}")
            print(f"Block: {utxo['block_height']} ({date})")
            print(f"Explorer: https://bitails.io/tx/{utxo['txid']}")


def main():
    parser = argparse.ArgumentParser(
        description='BSV UTXO Finder & Spender - Locate and spend UTXOs',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Find all UTXOs using Bitails
  %(prog)s -k <KEY> find
  
  # Find using WhatsOnChain
  %(prog)s -k <KEY> --api whatsonchain find
  
  # Find UTXOs in block range
  %(prog)s -k <KEY> find --start-block 700000 --end-block 750000
  
  # Find unspent UTXOs only
  %(prog)s -k <KEY> find --unspent-only
  
  # Spend all unspent UTXOs to an address
  %(prog)s -k <KEY> spend --to <RECIPIENT_ADDRESS>
  
  # Spend with different API provider
  %(prog)s -k <KEY> --api junglebus spend --to <RECIPIENT_ADDRESS>
  
  # Dry run (create but don't broadcast)
  %(prog)s -k <KEY> spend --to <RECIPIENT_ADDRESS> --dry-run
        """
    )
    
    parser.add_argument('-k', '--key', required=True, help='Private key in WIF format')
    parser.add_argument('--api', default='bitails', 
                       choices=['bitails', 'whatsonchain', 'junglebus'],
                       help='API provider to use (default: bitails)')
    parser.add_argument('--no-fallback', action='store_true',
                       help='Disable automatic fallback to other providers')
    
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    # Find command
    find_parser = subparsers.add_parser('find', help='Find UTXOs')
    find_parser.add_argument('--start-block', type=int, help='Starting block height')
    find_parser.add_argument('--end-block', type=int, help='Ending block height')
    find_parser.add_argument('--start-date', type=str, help='Starting date (YYYY-MM-DD)')
    find_parser.add_argument('--end-date', type=str, help='Ending date (YYYY-MM-DD)')
    find_parser.add_argument('--unspent-only', action='store_true', help='Show only unspent UTXOs')
    find_parser.add_argument('-v', '--verbose', action='store_true', help='Verbose output')
    
    # Spend command
    spend_parser = subparsers.add_parser('spend', help='Spend UTXOs')
    spend_parser.add_argument('--to', required=True, help='Recipient address')
    spend_parser.add_argument('--change', help='Change address (default: source address)')
    spend_parser.add_argument('--start-block', type=int, help='Only spend UTXOs from this block')
    spend_parser.add_argument('--end-block', type=int, help='Only spend UTXOs up to this block')
    spend_parser.add_argument('--start-date', type=str, help='Starting date (YYYY-MM-DD)')
    spend_parser.add_argument('--end-date', type=str, help='Ending date (YYYY-MM-DD)')
    spend_parser.add_argument('--dry-run', action='store_true', help='Create transaction but do not broadcast')
    spend_parser.add_argument('--fee', type=int, default=500, help='Fee per KB in satoshis (default: 500)')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # Parse dates
    start_date = None
    end_date = None
    
    if hasattr(args, 'start_date') and args.start_date:
        start_date = datetime.strptime(args.start_date, '%Y-%m-%d')
    
    if hasattr(args, 'end_date') and args.end_date:
        end_date = datetime.strptime(args.end_date, '%Y-%m-%d')
    
    # Initialize manager
    try:
        manager = BSVUTXOManager(
            args.key, 
            api_provider=args.api,
            fallback=not args.no_fallback
        )
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    
    # Execute command
    try:
        if args.command == 'find':
            utxos = manager.find_utxos(
                start_block=args.start_block,
                end_block=args.end_block,
                start_date=start_date,
                end_date=end_date,
                unspent_only=args.unspent_only
            )
            
            manager.print_summary(utxos)
            
            if args.verbose:
                manager.print_utxos(utxos, show_spent=not args.unspent_only)
        
        elif args.command == 'spend':
            # Find UTXOs to spend
            utxos = manager.find_utxos(
                start_block=args.start_block,
                end_block=args.end_block,
                start_date=start_date,
                end_date=end_date,
                unspent_only=True
            )
            
            manager.print_summary(utxos)
            
            # Spend them
            txid = manager.spend_utxos(
                utxos,
                args.to,
                change_address=args.change,
                dry_run=args.dry_run
            )
            
            if txid:
                print(f"\n✓ Successfully spent UTXOs!")
                print(f"  Transaction ID: {txid}")
    
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
