"""
    Programming Class 3: preparation task 4 HTTP request client
    The program demonstrates how to send an HTTP request to a server in Python.
    The HTTP request is a formatted string, with header and body separated by a blank line (\r\n\r\n).
    Run task4webserver.py first before you run this in a separate terminal.
    Author: Man Hou
"""

import socket

HOST = 'localhost'
PORT = 8080


def run_client():
    hostname = HOST
    #Section 1: We hardcoded a HTTP GET request.
    http_request = (
        'GET / HTTP/1.1\r\n'
        f'Host: {hostname}\r\n'
        '\r\n'
    )

    print('The hardcoded GET request.')
    print(http_request, end='')
    #Section 2: We use socket to send the messge to server. The same as task 3.
    try:
        with socket.create_connection((HOST, PORT)) as sock:
            sock.sendall(http_request.encode())
            print('HTTP GET request sent to server.')
    except OSError:
        print('Could not connect to server.')


if __name__ == '__main__':
    run_client()
