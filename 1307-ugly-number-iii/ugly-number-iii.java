class Solution {
    public int nthUglyNumber(int n, int a, int b, int c) {
        long ab = lcm(a, b), bc  = lcm(b, c);
        long ac = lcm(a, c), abc = lcm(ab, c);

        long lo = 1, hi = 2000000000L;

        while (lo < hi) {
            long m = lo + (hi - lo) / 2;
            long freq = m / a + m / b + m / c - m / ab - m / bc - m / ac + m / abc;
            
            if (freq < n)
                lo = m + 1;
            else
                hi = m;
        }

        return (int) lo;
    }

    long lcm(long a, long b) {
        return a / gcd(a, b) * b;
    }

    long gcd(long a, long b) {
        return b == 0 ? a : gcd(b, a % b);
    }
}