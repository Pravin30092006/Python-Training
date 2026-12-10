queue = ["Sadha", "Karthika", "Pavithara"]
queue.append("Hema")
queue.insert(0, "Divya")
served = queue.pop(0)
queue.remove("Karthika")
print("Served person:", served)
print("Waiting queue:", queue)