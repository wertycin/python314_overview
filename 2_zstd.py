from compression import zstd

data = 'long long long string'.encode('utf-8') * 100

compressed = zstd.compress(data)
# Для распаковки: zstd.decompress(compressed)

ratio = len(compressed) / len(data)
print(f'Ratio: {100*ratio}%')

# python3.14 2_zstd.py 
# Ratio: 1.6666666666666667%