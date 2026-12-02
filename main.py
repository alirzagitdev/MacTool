from modules.system_mac import get_system_mac
from modules.analyze_mac import analyze_mac

def show_mac_address_interfaces_system():
    result = get_system_mac()
    print('-'*50)
    print(f"{'Interface':22} {'Mac Address'}")
    print('-'*50)
    for iface, mac in result.items():
        print(f'{iface:19} {mac}')
    input('\nPress ENTER...')

def find_oui_mac_address():
    mac_address = input('Mac Address: ')
    oui = analyze_mac(mac_address)
    if oui == 'Unknown Vendor':
        print(f'\n{oui}')
        input('\nPress ENTER...')
    else:
        print('-'*60)
        print(f"{'Mac Address':39}{'OUI'}")
        print('-'*60)
        print(f'{mac_address:28}{oui}')
        input('\nPress ENTER...')



def main():
    while True:
        print("\n" + "="*50)
        print("                  MacTool v0.2")
        print("="*50)
        print("1.Show MacAddress Interfaces System")
        print("2.Find OUI Mac Address")
        print("3.Exit")
        print("="*50)

        choice = input('Choice: ').strip()

        if choice == '1':
            show_mac_address_interfaces_system()
        elif choice == '2':
            find_oui_mac_address()
        elif choice == '3':
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
