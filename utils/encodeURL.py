#!/usr/bin/env python3

import base64, argparse
from urllib.parse import quote
from base64 import b64encode

def getArguments():
    parser = argparse.ArgumentParser(description="De texto plano a BASE64_URLENCODE")
    parser.add_argument("--url-encode-b64", "-b",dest="url_encode_b64", type=str, help='Payload. Ex: <?php system("whoami"); ?>')
    parser.add_argument("--url-encode", "-u", dest="url_encode", type=str, help="Texto a urlencodear")
    parser.add_argument("--url-encode_full", "-uf", dest="url_encode_full", type=str, help="Encodea URL todos los caracteres")
    args = parser.parse_args()
    return args

def url_encode(payload):

    payload_url_encode = quote(payload, safe="")
    return payload_url_encode


def url_encode_b64(payload):
    
    payload_base64 = base64.b64encode(payload.encode()).decode()
    payload_b64_url_encode = quote(payload_base64, safe="")

    return payload_b64_url_encode



def url_encode_full(payload):
   
    payload_url_encode_full = quote(payload, safe="").replace(".","%2E")
    return payload_url_encode_full


def main():

    
    args = getArguments()

    
    print("\n")

    
    if args.url_encode_b64:
        payload_encode = url_encode_b64(args.url_encode_b64)
        print(payload_encode)

    elif args.url_encode:
        payload_encode = url_encode(args.url_encode)
        print(payload_encode)

    elif args.url_encode_full:
        payload_encode = url_encode_full(args.url_encode_full)
        print(payload_encode)
        

    print("\n")

if __name__ == '__main__':
    main()
