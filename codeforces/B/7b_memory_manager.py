from collections import namedtuple
mem_block = namedtuple("mem_block",["st", "ed"])

ILL = "ILLEGAL_ERASE_ARGUMENT"
NULL = "NULL"
EMPTY_BLOCK = mem_block(-1, -1)


class Memory:


    def __init__(self, size:int) -> None:
        self.blocks: dict[int,mem_block] = dict()
        self._size = size
        self._curr_cap = size
        self.last_id = 0

    def find_free(self, x:int) -> mem_block:
        if self._curr_cap < x:
            return EMPTY_BLOCK
        if len(self.blocks) < 1:
            return mem_block(0, x-1)
        ordered_blocks = sorted(self.blocks.values(), key= lambda v: v.st)
        last_free = 0
        for b in ordered_blocks:
            if b.st - last_free >= x:
                return mem_block(last_free, last_free+x-1)
            last_free = b.ed + 1
        if self._size - last_free >= x:
            return mem_block(last_free, last_free+x-1)
        return EMPTY_BLOCK

    def alloc(self, x:int) -> int | str:
        new_block =self.find_free(x)
        if new_block != EMPTY_BLOCK:
            next_id = self.last_id + 1
            self.blocks[next_id] = new_block
            self.last_id = next_id
            self._curr_cap -= x
            return next_id
        return NULL

    def erase(self, idt:int) -> str:
        if idt in self.blocks and self.blocks[idt] != EMPTY_BLOCK:
            self._curr_cap += self.blocks[idt].ed - self.blocks[idt].st + 1
            del self.blocks[idt]
            return
        return ILL
    
    def defragment(self):
        if len(self.blocks) < 1 or self._curr_cap == self._size:
            return

        ordered_blocks = dict(sorted(self.blocks.items(),key= lambda b: b[1].st))

        next_free = 0

        for b in ordered_blocks:
            gap = ordered_blocks[b].st - next_free
            self.blocks[b] = mem_block(self.blocks[b].st - gap, self.blocks[b].ed - gap)
            next_free = self.blocks[b].ed + 1

class MemSys:
    def __init__(self, size:int):
        self._mem = Memory(size)


    def get_commands_and_apply(self, total_commands):
        for _ in range(total_commands):
            cmd = input()
            self.apply(cmd)

    def apply(self, cmd:str):
        if cmd == "defragment":
            self._mem.defragment()
        elif "alloc" in cmd:
            _, x = cmd.strip().split(" ")
            print(self._mem.alloc(int(x)))
        elif "erase" in cmd:
            _, x = cmd.strip().split(" ")
            out = self._mem.erase(int(x))
            if out is not None:
                print(out)
     
    def apply_commands(self, cmds):
        for c in cmds:
            self.apply(c)


if __name__ =="__main__":
    t,m = tuple(map(int, input().split()))
    mem_sys = MemSys(m)
    #mem_sys.get_commands_and_apply(t)
    cmds = [input() for _ in range(t)]
    mem_sys.apply_commands(cmds)
        
