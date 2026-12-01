// SPDX-License-Identifier: Apache-2.0

public int main() {
    var result = 0;
    {
        var inner = 22;
        {
            var deepest = 23;
            result = inner + deepest;
        };
    };
    return result;
};
