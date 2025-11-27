my_dict={"apple":10,"banana":12,"cherry":15,"date":7}
ascending=dict(sorted(my_dict.items()))
descending=dict(sorted(my_dict.items(),reverse=True))
print("original Dictionary:",my_dict)
print("Ascending Dcitionary:",ascending)
print("Descending Dictionary:",descending)