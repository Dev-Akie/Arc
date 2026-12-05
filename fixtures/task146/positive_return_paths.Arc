// SPDX-License-Identifier: Apache-2.0
private int choose(bool ready) {
    if (ready) { return 42; } else { return 41; };
};
public int main() { return choose(true); };
