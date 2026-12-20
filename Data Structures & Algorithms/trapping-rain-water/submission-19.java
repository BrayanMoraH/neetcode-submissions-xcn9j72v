class Solution {
    public int trap(int[] height) {
        int [] left = new int [height.length];
        int [] right = new int [height.length];

        int maxValue = 0;

        for(int i = 0; i < height.length; i++){
            maxValue = Math.max(height[i], maxValue);
            left[i] = maxValue;
        }

        maxValue = 0;

        for(int i = height.length - 1; i >= 0; i--){
            maxValue = Math.max(height[i], maxValue);
            right[i] = maxValue;
        }

        int currentSum = 0;
        for(int i = 0; i < height.length; i++){
            currentSum += Math.min(left[i], right[i]) - height[i];
        } 


        return currentSum;
    }
}
