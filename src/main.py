
"""
main.py

Entry point for RIPE Atlas Anycast discovery and chord diagram generation.
Handles traceroute retrieval, AS lookups, and visualization.
"""
import sys
import time
from api.ripe_atlas import get_traceroutes, get_traceroute_result
from diagrams.chord_diagram import create_chord_diagram
from utils.as_lookup import ASLookup

class AnycastDiscoveringWithAtlas:
    """
    Orchestrates the process of discovering anycast relationships using RIPE Atlas traceroutes
    and visualizing them as a chord diagram.
    """
    def __init__(self):
        """
        Initialize the AnycastDiscoveringWithAtlas instance and AS lookup utility.
        """
        self.as_lookup = ASLookup()
        self.as_relationships = {}

    def extract_as_relationships(self, traceroute_data, dst_addr):
        """
        Given traceroute result_data, adds relations to the main map.
        Args:
            traceroute_data (dict or list): The traceroute result data.
            dst_addr (str): The destination IP address.
        """
    
        for probe in traceroute_data:
            origin_ip = probe.get("from")
            origin_as = self.as_lookup.lookup(origin_ip) if origin_ip else None
            # look at existing as_relationships if the origin is already there to nor evaluate again
            if origin_as in self.as_relationships:
                continue

            executions = probe.get("result", [])
            counter = 0
            for execution in executions:
                counter += 1
                # out . write a spinning line -\|/ 
                spinner = ['-', '\\', '|', '/']
                sys.stdout.write('\b' + f"{spinner[counter % 4]}")
                sys.stdout.flush()
                hops = execution.get("result", [])
                if not hops:
                    continue
                # Find last hop (or last-1 if last is destination)
                last_hop_idx = len(hops) - 1
                last_hop = hops[last_hop_idx]
                last_answer = last_hop.get("result", [])
                if not last_answer:
                    continue
                last_ip = last_answer[0].get("from")
                # If last hop IP is same as destination, use previous hop
                if  last_ip == dst_addr and last_hop_idx > 0:
                    last_hop = hops[last_hop_idx - 1]
                    last_answer = last_hop.get("result", [])
                    if not last_answer:
                        continue
                    last_ip = last_answer[0].get("from")
                responding_as = self.as_lookup.lookup(last_ip) if last_ip else None
                if origin_as and responding_as and origin_as != responding_as:
                    self.as_relationships[origin_as] = responding_as

    def discover(self, dst_address=None):
        """
        Retrieve traceroutes for the given IP address, perform AS lookups, and generate a chord diagram.
        Displays a progress bar while processing traceroutes.
        Args:
            ip_address (str): The IP address to query traceroutes for.
        """
        traceroutes = get_traceroutes(dst_address)
        print("DEBUG: traceroutes structure:", traceroutes)

        if not traceroutes:
            print("No traceroutes found for the specified IP address.")
            return

        total = traceroutes.get('count')
        
        results = traceroutes.get('results', [])
        bar_length = 40
        for idx, measurement in enumerate(results, 1):
            result_url = measurement.get('result')
            if not result_url:
                continue
            result_data = get_traceroute_result(result_url)
            if not result_data:
                continue
            
            self.extract_as_relationships(result_data, dst_address)
            
            # Progress bar
            progress = idx / total
            filled_len = int(bar_length * progress)
            progress_bar = '=' * filled_len + '-' * (bar_length - filled_len)
            sys.stdout.write(f"\r[{progress_bar}] Processing traceroute {idx} of {total} ")
            sys.stdout.flush()
        print()  # Move to next line after bar
        create_chord_diagram(dst_address, self.as_relationships)
        print("Chord diagram generated successfully.")

if __name__ == "__main__":
    adc = AnycastDiscoveringWithAtlas()
    adc.discover("8.8.8.8")