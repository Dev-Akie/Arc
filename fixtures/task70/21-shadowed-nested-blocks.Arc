// SPDX-License-Identifier: Apache-2.0

public int main() {
    var value = 1;
    if (true) {
        var value = 2;
        if (true) {
            var value = 3;
            print(value);
        };
        print(value);
    };
    print(value);
    return value;
};
