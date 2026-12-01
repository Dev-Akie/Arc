// SPDX-License-Identifier: Apache-2.0

public int main() {
    var result = 0;
    if (false) {
        result = 21;
    } else if (true) {
        if (true) {
            result = 22;
        } else {
            result = 23;
        };
    } else {
        result = 24;
    };
    return result;
};
