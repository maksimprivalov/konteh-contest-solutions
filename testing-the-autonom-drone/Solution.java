import java.util.HashMap;
import java.util.List;
import java.util.Map;

class Result {

    /*
     * Complete the 'countIntervals' function below.
     *
     * The function is expected to return a LONG_INTEGER.
     * The function accepts following parameters:
     *  1. INTEGER n
     *  2. INTEGER target
     *  3. INTEGER_ARRAY delta
     */

    public static long countIntervals(int n, int target, List<Integer> delta) {

        Map<Long, Long> prefixCount = new HashMap<>();
        prefixCount.put(0L, 1L);

        long prefixSum = 0;
        long count = 0;

        for (int value : delta) {

            prefixSum += value;

            if (prefixCount.containsKey(prefixSum - target)) {
                count += prefixCount.get(prefixSum - target);
            }

            prefixCount.put(prefixSum, prefixCount.getOrDefault(prefixSum, 0L) + 1);
        }

        return count;
    }

}