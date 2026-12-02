import tool

a=tool.get_arched_history.get_by_tag("**Tag:** testing_notes")
print(f"get_by_tag:{a}")
b=tool.get_arched_history.get_contex(a[0][0])
print(f"get_contex:{b}")