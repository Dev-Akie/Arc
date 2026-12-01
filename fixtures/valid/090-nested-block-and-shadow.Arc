// SPDX-License-Identifier: Apache-2.0

public int main() {
    var value = 90;
    {
        var value_inner = value + 1;
        print(value_inner);
    };
    return value;
};

