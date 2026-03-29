#!/usr/bin/env python3
"""Turbo code encoder/decoder simulation."""
import sys, random

def rsc_encode(bits, feedback=[1,1,1]):
    state = [0]*(len(feedback)-1); parity = []
    for b in bits:
        inp = b ^ state[-1] if state else b
        out = inp
        for i, f in enumerate(feedback[1:]):
            out ^= f * state[i] if i < len(state) else 0
        parity.append(out)
        state = [inp] + state[:-1]
    return parity

def interleave(bits, perm):
    return [bits[p] for p in perm]

def turbo_encode(bits):
    n = len(bits)
    perm = list(range(n)); random.shuffle(perm)
    p1 = rsc_encode(bits)
    p2 = rsc_encode(interleave(bits, perm))
    return bits, p1, p2, perm

def add_noise(bits, ber=0.05):
    return [b ^ (1 if random.random() < ber else 0) for b in bits]

def main():
    random.seed(42)
    data = [random.randint(0,1) for _ in range(20)]
    sys_bits, p1, p2, perm = turbo_encode(data)
    print(f"Data: {data}")
    print(f"Parity1: {p1}")
    print(f"Parity2: {p2}")
    noisy = add_noise(sys_bits, 0.1)
    errors = sum(a != b for a,b in zip(data, noisy))
    print(f"Channel errors: {errors}/{len(data)}")

if __name__ == "__main__": main()
