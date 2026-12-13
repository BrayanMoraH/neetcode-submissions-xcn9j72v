class Solution {
    public int longestConsecutive(int[] nums) {
        int maxValue = 0;
        Set<Integer> values = new HashSet<>();

        for(Integer current: nums){
            values.add(current);
        }

        for(Integer value: values){
            int currentSum = 1;

            if(!values.contains(value - 1)){
                int current = value + 1; 

                while(values.contains(current)){
                    currentSum++;
                    current++;
                }
            }

            maxValue = Math.max(maxValue, currentSum);
        }

        return maxValue;
    }
}
