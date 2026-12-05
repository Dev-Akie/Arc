// SPDX-License-Identifier: Apache-2.0
var shared = 3;
const seed: int = 2;
public int main() {
    var value = seed;
    value = 4;
    value += 2;
    value -= 1;
    value *= 2;
    value /= 2;
    value %= 3;
    shared += value;
    return shared;
};
