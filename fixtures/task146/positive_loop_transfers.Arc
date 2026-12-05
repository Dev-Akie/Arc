// SPDX-License-Identifier: Apache-2.0
public int main() {
    var value = 0;
    while (value < 3) {
        value += 1;
        switch (value) {
            option 1 { continue; }
            option 2 { break; }
            default { value += 1; }
        };
        value += 100;
    };
    return value;
};
