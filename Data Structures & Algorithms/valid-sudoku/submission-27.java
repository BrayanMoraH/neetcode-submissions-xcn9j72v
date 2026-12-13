class Solution {
    public boolean isValidSudoku(char[][] board) {
        Map<Integer, Set<Character>> ROWS = new HashMap<>();
        Map<Integer, Set<Character>> COLS = new HashMap<>();
        Map<String, Set<Character>> SQUARE = new HashMap<>();

        for(int row = 0; row < 9; row++){
            for(int col = 0; col < 9; col++){
                if(board[row][col] == '.') continue;

                String squareKey = (row / 3) + "," + (col / 3);

                if(ROWS.computeIfAbsent(row, k -> new HashSet<>()).contains(board[row][col]) 
                || COLS.computeIfAbsent(col, k -> new HashSet<>()).contains(board[row][col]) ||
                SQUARE.computeIfAbsent(squareKey, k -> new HashSet<>()).contains(board[row][col])){
                    return false;
                }

                ROWS.get(row).add(board[row][col]);
                COLS.get(col).add(board[row][col]);
                SQUARE.get(squareKey).add(board[row][col]);
            }
        }

        return true;
    }
}
