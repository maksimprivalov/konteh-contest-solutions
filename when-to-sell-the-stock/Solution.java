import java.util.ArrayList;
import java.util.List;
import java.util.Stack;

class Result {

    /*
     * Complete the 'calculateWaitDays' function below.
     *
     * The function is expected to return an INTEGER_ARRAY.
     * The function accepts following parameters:
     *  1. INTEGER n
     *  2. INTEGER_ARRAY prices
     */

    public static List<Integer> calculateWaitDays(int n, List<Integer> prices) {

        int[] res = new int[n];
        Stack<int[]> stack = new Stack<>(); // [price, index]

        for (int i = 0; i < n; i++) {
            int price = prices.get(i);

            while (!stack.isEmpty() && price > stack.peek()[0]) {
                int[] pair = stack.pop();
                res[pair[1]] = i - pair[1];
            }

            stack.push(new int[]{price, i});
        }

        List<Integer> answer = new ArrayList<>(n);
        for (int x : res) {
            answer.add(x);
        }

        return answer;
    }

}