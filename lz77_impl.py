#!/usr/bin/env python3
"""LZ77 compression/decompression."""
import sys

def compress(data, window=4096, lookahead=18):
    i=0; tokens=[]
    while i<len(data):
        best_offset=best_length=0
        start=max(0,i-window)
        for j in range(start,i):
            length=0
            while length<lookahead and i+length<len(data) and data[j+length]==data[i+length]:
                length+=1
            if length>best_length: best_offset=i-j; best_length=length
        if best_length>2:
            tokens.append((best_offset,best_length,data[i+best_length] if i+best_length<len(data) else 0))
            i+=best_length+1
        else:
            tokens.append((0,0,data[i])); i+=1
    return tokens

def decompress(tokens):
    result=bytearray()
    for offset,length,char in tokens:
        if length>0:
            start=len(result)-offset
            for i in range(length): result.append(result[start+i])
        if char: result.append(char)
    return bytes(result)

if __name__ == "__main__":
    data=(sys.argv[1] if len(sys.argv)>1 else "AABCBBABC"*10).encode()
    tokens=compress(data)
    restored=decompress(tokens)
    ratio=len(tokens)*3/len(data)*100
    print(f"Original:    {len(data)} bytes")
    print(f"Compressed:  {len(tokens)} tokens (~{len(tokens)*3} bytes)")
    print(f"Ratio:       {ratio:.1f}%")
    print(f"Match:       {data==restored}")
