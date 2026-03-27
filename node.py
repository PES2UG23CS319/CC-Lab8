import raftos
import asyncio
import sys

TOTAL_NODES = 5

PORTS = {i: 8000 + i for i in range(1, TOTAL_NODES + 1)}

async def main(node_id):
    port = PORTS[node_id]

    # cluster using container names
    cluster = [f"node{i}:{PORTS[i]}" for i in range(1, TOTAL_NODES + 1)]

    # ✅ OLD raftos syntax (IMPORTANT FIX)
    await raftos.register(f"node{node_id}:{port}", cluster=cluster)

    print(f"Node {node_id} started on port {port}", flush=True)

    while True:
        leader = raftos.get_leader()

        if leader == f"node{node_id}:{port}":
            print(f"[LEADER Node {node_id}] I am leader", flush=True)
        else:
            print(f"[FOLLOWER Node {node_id}] Leader: {leader}", flush=True)

        await asyncio.sleep(3)

if __name__ == "__main__":
    node_id = int(sys.argv[1])
    asyncio.run(main(node_id))