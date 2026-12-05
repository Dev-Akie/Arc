// SPDX-License-Identifier: Apache-2.0
public int main() {
    var value = 10;
    if (true) {
        var value = value + 1;
        if (true) { var value = value + 1; print(value); };
        print(value);
    };
    if (true) { var value = value + 2; print(value); };
    return value;
};
