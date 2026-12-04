import tool

a=tool.get_arched_history.get_by_tag('"Testing_Note_Exchange"',with_title=True)
print(f"get_by_tag:{a[0][0]},type:{type(a[0][0])}")
b=tool.get_arched_history.get_contex(str(a[0][0]))
print(f"get_contex:{b}")