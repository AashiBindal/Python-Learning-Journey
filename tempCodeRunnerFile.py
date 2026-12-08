
with open('BigFile.txt' , 'r') as f:

    chunk_size = 200

    while len(f.read(chunk_size)) >0:
        print(f.read(chunk_size))
        f.read(chunk_size)
