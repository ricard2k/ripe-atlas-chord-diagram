"""
as_lookup.py

Provides the ASLookup class for persistent Autonomous System (AS) lookups using RIPEstat API.
Includes disk-based caching for efficiency across program runs.
"""
import json
import os
import time
from builtins import open
import socket
import requests

class ASLookup:
    """
    Persistent Autonomous System (AS) lookup utility.
    Loads and saves a disk-based cache, and queries RIPEstat API for AS numbers.
    """
    CACHE_FILE = os.path.join(os.path.dirname(__file__), 'as_cache.json')

    def __init__(self):
        """
        Initialize ASLookup instance and load persistent cache from disk.
        """
        self.cache = self._load_cache()

    def _load_cache(self):
        """
        Load the AS lookup cache from disk if available, filtering out entries older than 15 days.
        Returns:
            dict: The loaded cache, or an empty dict if not found or error.
        """
        max_age = 15 * 24 * 3600  # 15 days in seconds
        now = time.time()
        filtered_cache = {}
        if os.path.exists(self.CACHE_FILE):
            try:
                with open(self.CACHE_FILE, 'r', encoding='utf-8') as f:
                    raw_cache = json.load(f)
                for ip, entry in raw_cache.items():
                    # entry should be dict: {"asn": ..., "timestamp": ...}
                    if isinstance(entry, dict) and "asn" in entry and "timestamp" in entry:
                        if now - entry["timestamp"] <= max_age:
                            filtered_cache[ip] = entry
            except Exception as e:
                print(f"Error loading AS cache: {e}")
                return {}
        return filtered_cache

    def _save_cache(self):
        """
        Save the current AS lookup cache to disk.
        """
        try:
            with open(self.CACHE_FILE, 'w', encoding='utf-8') as f:
                json.dump(self.cache, f)
        except Exception as e:
            print(f"Error saving AS cache: {e}")

    def lookup(self, ip: str) -> int:
        """
        Look up the Autonomous System (AS) number for a given IP address.
        Uses cache if available, otherwise queries RIPEstat API and updates cache.
        Args:
            ip (str): The IP address to look up.
        Returns:
            int or None: The AS number if found, else None.
        """
        import time
        entry = self.cache.get(ip)
        if entry and isinstance(entry, dict) and "asn" in entry:
            return entry["asn"]

        # Convert the IP address to a hostname
        try:
            hostname = socket.gethostbyaddr(ip)[0]
        except socket.herror:
            return None

        # Use the RIPEstat API to get the AS number
        url = f"https://stat.ripe.net/data/as-names/data.json?resource={hostname}"
        try:
            response = requests.get(url, timeout=10)
        except requests.RequestException as e:
            print(f"Error fetching AS information: {e}")
            return None

        if response.status_code == 200:
            try:
                data = response.json()
            except Exception as e:
                print(f"Error decoding AS information JSON: {e}")
                return None
            if 'data' in data and 'asns' in data['data']:
                asn = data['data']['asns'][0]['asn']
                self.cache[ip] = {"asn": asn, "timestamp": time.time()}
                return asn
        return None

    def __del__(self):
        """
        Destructor: Save the cache to disk when the instance is destroyed.
        """
        self._save_cache()