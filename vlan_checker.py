def verificar_vlan(vlan):
    if 1 <= vlan <= 1005:
        return "Rango normal (1-1005)"
    elif 1006 <= vlan <= 4094:
        return "Rango extendido (1006-4094)"
    else:
        return "VLAN fuera de rango válido (1-4094)"

vlan = int(input("Ingrese el número de VLAN: "))
print(f"La VLAN {vlan} corresponde al: {verificar_vlan(vlan)}")
