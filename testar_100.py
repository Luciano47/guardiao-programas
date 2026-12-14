from guardiao import verificar
ok=sum(1 for i in range(50) if verificar({f"a{i}":"x"},{f"a{i}":"x"})==[])+sum(1 for i in range(50) if verificar({f"b{i}":"x"},{f"b{i}":"y"})==[f"b{i}"])
print(f"{ok}/100"); assert ok==100
