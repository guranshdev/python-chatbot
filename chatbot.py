def chatbot():
	while True:
		user = input("User : ")
		
		if user == "joke" :
			print("Bot: Why did the computer go to school? To improve its memory!")
			
		elif user == "hello":
			print("Bot: Hi there!")
			
		elif user =="your name":
			print("Bot: I am PythonBot")
		
		elif user == "bye" :
			print("Bot: Bye!")
			break 
			
		else :
			print("Bot: I don't understand.")

chatbot()
