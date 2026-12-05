// SPDX-License-Identifier: Apache-2.0
private int match(string key) {
    switch (key) { option "Arc" { return 42; } default { return 0; } };
};
public int main() { return match("Arc"); };
