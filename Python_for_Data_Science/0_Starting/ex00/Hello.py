ft_list = ["Hello"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "Hello", "tutu!"}
ft_dict = {"Hello" : "titi!"}

#my code
#list
ft_list.append("World!")

#tuple
ft_tuple1 = (ft_tuple[0],)
ft_tuple2 = ("Germany!",)
ft_tuple = ft_tuple1 + ft_tuple2
# also: ft_tuple = ft_tuple[:1] + ("Germany!",) -> with slicing

#set
ft_set.remove("tutu!")
ft_set.add("Berlin!")

# a = {"Hello", "Berlin!"}
# b = {"Berlin!", "Hello"}
# print(a == b) -> same set


#dictionary
ft_dict["Hello"] = "42Berlin!"


print("--------")
print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)



