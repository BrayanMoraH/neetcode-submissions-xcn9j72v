class Solution {
    public int maxArea(int[] heights) {
        int left = 0;
        int right = heights.length - 1;
        int maxValue = 0;

        while(left < right){
            int currentMin = Math.min(heights[left], heights[right]);
            int diameter = right - left;

            int result = currentMin * diameter;

            maxValue = Math.max(result, maxValue);

            if(heights[left] < heights[right]){
                left++;
            }else {
                right--;
            }
        }

        return maxValue;
    }
}
