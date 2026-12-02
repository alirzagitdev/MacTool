from mac_vendor_lookup import MacLookup

lookup = MacLookup()

def normalize_mac(mac_address:str):

    clean_mac = ''.join(c for c in mac_address if c.isalnum())
    
    if len(clean_mac) != 12:
        return None #

    formatted = ':'.join(clean_mac[i:i+2] for i in range(0, 12, 2))
    return formatted.upper()
    



def analyze_mac(mac_address:str):
    try:
        return lookup.lookup(normalize_mac(mac_address))
    except KeyError:
        return 'Unknown Vendor'





