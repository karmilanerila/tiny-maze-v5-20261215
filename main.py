import os
import sys
file = os.listdir(os.environ.get('MAKEFUN_INPUT_DIR', '/input'))[0]
sys.stdout = open(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output') + '/' + file[:-2] + 'out', 'w')
for line in open(os.environ.get('MAKEFUN_INPUT_DIR', '/input') + '/' + file).read().split(' ')[1:]:
    size = int(line.split()[0]) + 1
    dist = {node: -1 for node, value in enumerate(line) if value in '.SE'}
    dist[line.find('E')] = 0
    queue = [line.find('E')]
    for node in queue:
        for nxt in node - 1, node + 1, node - size, node + size:
            if dist.get(nxt) == -1:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    print(dist[line.find('S')])
