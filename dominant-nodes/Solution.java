import java.util.LinkedList;
import java.util.List;
import java.util.Queue;

class Result {

    static class TreeNode {
        int val;
        TreeNode left;
        TreeNode right;

        TreeNode(int val) {
            this.val = val;
        }
    }

    public static int countDominantNodes(int n, List<String> nodes) {

        if (n == 0 || nodes.get(0).equals("null")) {
            return 0;
        }

        // Kreiranje stabla BFS-om (null čvorovi nemaju djecu u level-order formatu)
        TreeNode root = new TreeNode(Integer.parseInt(nodes.get(0)));
        Queue<TreeNode> queue = new LinkedList<>();
        queue.add(root);
        int idx = 1;

        while (!queue.isEmpty() && idx < n) {
            TreeNode current = queue.poll();

            if (idx < n) {
                if (!nodes.get(idx).equals("null")) {
                    current.left = new TreeNode(Integer.parseInt(nodes.get(idx)));
                    queue.add(current.left);
                }
                idx++;
            }

            if (idx < n) {
                if (!nodes.get(idx).equals("null")) {
                    current.right = new TreeNode(Integer.parseInt(nodes.get(idx)));
                    queue.add(current.right);
                }
                idx++;
            }
        }

        // Pokretanje DFS
        return count(root, root.val);
    }

    // Rekurzivni DFS
    private static int count(TreeNode node, int maxValue) {

        if (node == null) {
            return 0;
        }

        int result = 0;

        if (node.val >= maxValue) {
            result = 1;
            maxValue = node.val;
        }

        result += count(node.left, maxValue);
        result += count(node.right, maxValue);

        return result;
    }

}