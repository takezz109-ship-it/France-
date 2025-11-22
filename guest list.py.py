#student name : Mbelika Malvin Musi 
#department: software engineering
#student matricule number: 
guest_list = ["junior, angela, king, oxford"]

for guest in  guest_list:
    print("junior you are invited to dinner")
    print("angela you are invited to dinner")
    print("king you are invited to dinner")
    print("oxford you are invited to dinner")

    guest_list = ["junior, angela, king, oxford"]
    guest_who_cant_make_it =("junior")

print(f"sadly, {guest_who_cant_make_it}, cant make it")
del guest_list[0]

guest_list.insert(0, "thomas") 

print("thomas you are invited to dinner")
print("angela you are invited to dinner")
print("king you are invited to dinner")
print("oxford you are invited to dinner")

guest_list = ["thomas, angela, king, oxford"]

print("good news everyone! i just found a bigger dinner table.")

guest_list.insert(0, "jude")
guest_list.insert(2, "micheal")
guest_list.append("prince")

print("jude, iminviting you to dinner")
print("thomas,im inviting you to dinner")
print("micheal, im inviting you to dinner")
print("angela, im inviting you to dinner")
print("king, im inviting you to dinner")
print("oxford, im inviting you to dinner")
print("prince, im inviting you to dinner")


