"""
    Programming Class 3: preparation task 3 client
    The program demonstrates how a user input can be sent to a server using sockets
    Run task3server.py first before you run this in a separate terminal.
    Author: Man Hou
"""
import socket

HOST = 'localhost'
PORT = 12345

def run_client():
	# ignore all the try..catch for now.
	try:
		message = input('Enter a message: ')
	except EOFError:
		return
	try:# Section 1: socket handles communication, we define the destination and port here.
		with socket.create_connection((HOST, PORT)) as s:
			s.sendall((message + '\n').encode())# Section 2: send bytes to the server
			print('Message sent')
	except OSError:#if server is not running, you will see message below
		print('Could not connect to server')


if __name__ == '__main__':
	run_client()
