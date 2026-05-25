"""
    This is the template for Activity 4
    Please folow the Canvas instructions to complete the code.
    You can remove any code if needed.
    Author: Man Hou
"""

import socket

HOST = 'localhost'
PORT = 8080


def run_server():
    #section 1: create socket object and listen for incoming connections
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((HOST, PORT))
        server_socket.listen()
        print(f'Server listening on port {PORT}')

        try:# Section 2: Program keep running because server is listening. "Crtl C" to quit.
            while True:
                client_socket, client_address = server_socket.accept()
                with client_socket:
                    request = []
                    while True:#Section 3: Read incoming HTTP request. The request has multiple lines.
                        data = client_socket.recv(1024)
                        if not data:
                            break
                        request.append(data.decode(errors='replace'))
                        # To make things eaiser, we are not reading body.
                        if '\r\n\r\n' in ''.join(request):
                            break     
                    request_text = ''.join(request)
                    '''
                    TODO 1: see what you get from signup.html
                    '''
                    request_lines = request_text.splitlines()
                    headers = '\n'.join(request_lines)
                    print('Received request:')
                    print(headers)
                    # Section 4: Send HTTP response. We are sending response with body. Thus, Content-Length is needed.
                    '''
                    TODO 2: parse the request and generate an appropriate response.
                    How do you know the request is asking for signup, not other website?
                    Can we send different response for different request? 
                    For example, If the request is asking for "/login", we can send the login page HTML to the client. 
                    '''
                    http_response = (
                        'HTTP/1.1 200 OK\r\n'
                        'Content-Type: text/plain\r\n'
                        'Content-Length: 13\r\n'
                        '\r\n'
                        'Hello, world!'
                    )
                    client_socket.sendall(http_response.encode())
        except KeyboardInterrupt:
            print('\nServer shutting down')


if __name__ == '__main__':
    run_server()
