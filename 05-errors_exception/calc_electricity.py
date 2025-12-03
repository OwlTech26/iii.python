import sys

def assemble_input_params(pwr_cons_str):
    return [abs(int(pwr_cons_str[0])), abs(int(pwr_cons_str[1]))]

def check_input(pwr_cons_str):
    ret_stat = [False, False]
    
    if len(pwr_cons_str) < 2:
        print(f"Nem megfelelő adat bevitel '{pwr_cons_str}'! Példa: '123 456'")
        return ret_stat
    
    if pwr_cons_str[0].isnumeric() == True:
        ret_stat[0] = True
    else:
        print(f"Nem megfelelő adat formátum: {pwr_cons_str[0]}")

    if pwr_cons_str[1].isnumeric() == True:
        ret_stat[1] = True
    else:
        print(f"Nem megfelelő adat formátum: {pwr_cons_str[1]}")

    return ret_stat

def get_cli_params():
    pwr_cons_str = [sys.argv[1], sys.argv[2]]
    pwr_cons_str.append(all(stat == True for stat in check_input(pwr_cons_str)))
    
    return pwr_cons_str

def get_input():
    input_valid = False
    while input_valid == False:
        pwr_cons_str = input("N/É fogyasztás ('123 456') [kWh]: ").split()
        input_valid = all(stat == True for stat in check_input(pwr_cons_str))

    return assemble_input_params(pwr_cons_str)
    
def display_cons(pwr_cons):
    print("Fogyasztás:")
    print("Nappali: " + str(pwr_cons[0]) + " kWh" + ", éjszakai: " + str(pwr_cons[1]) + " kWh")

def calc_electricity(cmd_cli):
    pwr_cons_str = ['0', '0']
    input_params = pwr_cons_str + [True]
    if cmd_cli == False:
        pwr_cons_str = get_input()
    else:
        input_params = get_cli_params()
        pwr_cons_str = input_params[0:2]

    if input_params[2] == True:
        pwr_cons = assemble_input_params(pwr_cons_str)
        display_cons(pwr_cons)
        display_result(calc_amount(pwr_cons))


def display_result(amount_sum):
    print("--Költség---")
    print("  Összesen: " + str(amount_sum) + ",- Ft")

def calc_amount(pwr_cons):
    pwr_discount_limit = 214
    tax = 1.27
    price_netto_dict = {
        "A1_discount": 5.11,
        "A1_market":   31.8,
        "B_discount":  2.05,
        "B_market":    31.8,
        "A1_trans":    9.8,
        "A1_traffic":  13.6,
        "B_trans":     9.8,
        "B_traffic":   6.38,
        "A1_fund":     120.5,
        "B_fund":      39.5,
    }

    try:
        pwr_cons_day_discount   = pwr_cons[0]
        pwr_cons_night_discount = pwr_cons[1]
        pwr_cons_day_market   = 0
        pwr_cons_night_market = 0
        if pwr_cons[0] > pwr_discount_limit:
            pwr_cons_day_discount = pwr_discount_limit
            pwr_cons_day_market   = pwr_cons[0] - pwr_discount_limit
        if pwr_cons[1] > pwr_discount_limit:
            pwr_cons_night_discount = pwr_discount_limit
            pwr_cons_night_market   = pwr_cons[1] - pwr_discount_limit
            
        price_a1_cons  = price_netto_dict["A1_discount"] * pwr_cons_day_discount + price_netto_dict["A1_market"] * pwr_cons_day_market
        price_a1_sys   = (price_netto_dict["A1_trans"]  + price_netto_dict["A1_traffic"]) * pwr_cons[0] + price_netto_dict["A1_fund"]
        price_b_cons   = price_netto_dict["B_discount"] * pwr_cons_night_discount + price_netto_dict["B_market"] * pwr_cons_night_market
        price_b_sys    = (price_netto_dict["B_trans"]  + price_netto_dict["B_traffic"]) * pwr_cons[1] + price_netto_dict["B_fund"]
        price_cons     = price_a1_cons + price_b_cons
        price_sys      = price_a1_sys + price_b_sys

        return round((price_cons + price_sys) * tax, 1)
    except:
        print("Unable to calculate the electricity.")
        return "N/A"
    

if __name__ == "__main__":
    cmd_cli = True
    if len(sys.argv) < 3:
        cmd_cli = False
    calc_electricity(cmd_cli)
    



