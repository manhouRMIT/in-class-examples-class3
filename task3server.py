"""
    Programming Class 3: preparation task 3 server
    The program demonstrates how server program keeps running to recieve message
    Run this program first and then run the task3client.py
    Author: Man Hou
"""

import socket

HOST = 'localhost'
PORT = 12345


def run_server():
	# Section 1: create socket object and listen for incoming connections
	with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
		s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
		s.bind((HOST, PORT))
		s.listen()
		print('Server listening on', PORT)
		try:
			# Section 2: Server runs forever, waiting for incoming connections
			while True:
				conn, _addr = s.accept()
				with conn:
						data = conn.recv(4096)
						if not data:
							print('Client closed connection')
							continue
						# Section 3: convert the coming bytes to a string
						msg = data.decode(errors='replace').rstrip('\n')
						print('Received:', msg)
		except KeyboardInterrupt:
			print('\nServer shutting down')

if __name__ == '__main__':
	run_server()