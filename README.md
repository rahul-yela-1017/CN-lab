# Computer Networks Lab

Small Python programs for practicing client-server communication, socket programming, and basic name resolution. The examples are intended to run locally on one computer and use the loopback address (`127.0.0.1`).

## What is included

| Files | Demonstration |
| --- | --- |
| `server.py`, `client.py` | TCP message server and interactive client. The server handles clients in separate threads and replies with the message it received. |
| `dns_server.py`, `dns_client.py` | A simple TCP-based DNS lookup demonstration. The server checks a small in-memory cache, then tries the operating system's DNS resolver. |
| `udp_server.py`, `udp_client.py` | Connectionless UDP messaging. The server sends a response for each message and shuts down when it receives `exit`. |
| `create_docx.py`, `create_docx2.py`, `create_docx3.py` | Python scripts that generate sample lab report documents for Experiments 1–3. |

The DNS example is an educational TCP request/response program; it does not implement the DNS wire protocol.

## Requirements

- Python 3
- No third-party packages are needed for the socket examples.
- To run the report-generation scripts, install `python-docx`:

  ```sh
  python -m pip install python-docx
  ```

## Run the examples

Run each server and its client in separate terminals from the project directory.

### TCP message server

Terminal 1:

```sh
python server.py
```

Terminal 2:

```sh
python client.py
```

Type messages in the client. Enter `exit` to close that client connection.

### DNS lookup demonstration

Terminal 1:

```sh
python dns_server.py
```

Terminal 2:

```sh
python dns_client.py
```

Enter a domain name to look it up. Cached entries are returned from the server's in-memory cache; other names are resolved using the machine's configured DNS resolver. Enter `exit` to close the client connection.

### UDP messaging

Terminal 1:

```sh
python udp_server.py
```

Terminal 2:

```sh
python udp_client.py
```

Enter a message to receive an echo from the server. Enter `exit` to send the shutdown request and stop the UDP server.

## Network settings

The scripts bind to `127.0.0.1`, so they accept connections only from the same computer. The TCP message and UDP examples use port `5000`; the DNS demonstration uses TCP port `5353`. If a port is already in use, stop the other process using it before starting the corresponding server.

## Generate the sample reports

After installing `python-docx`, run the desired script from the project directory:

```sh
python create_docx.py
python create_docx2.py
python create_docx3.py
```

Each script writes its corresponding `Experiment 1.docx`, `Experiment 2.docx`, or `Experiment 3.docx` file to the current directory. Generated Word documents are not included in this repository.
