import datetime as dt 


cas = dt.datetime.now()

print(cas)

print(cas.month)
print(cas.day)
print(cas.second)

#delta time používáe pro odečítání, přičítání nebo porovnání času

print(f"Teď je {cas}")

minus10 = cas - dt.timedelta(minutes=10)
print(f"Momentalne je čas -10 minut je {minus10}")

#pomoci delta vlastni cas
vlastni_cas = dt.datetime(2025, 11, 18, 15, 5 )
print(vlastni_cas)

cas_do_prestavky = vlastni_cas - cas
print(f"Do prestavky zbyva {cas_do_prestavky}")