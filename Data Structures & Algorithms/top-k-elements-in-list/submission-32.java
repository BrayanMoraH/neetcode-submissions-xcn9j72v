class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        int n = nums.length + 1;
        List<Integer>[] values = new List [n];
        Map<Integer, Integer> counts = new HashMap<>();

        for(int i = 0; i < n; i++){
            values[i] = new ArrayList<>();
        }

        for(Integer num: nums){
            counts.put(num, counts.getOrDefault(num, 0) + 1);
        }

         for(Map.Entry<Integer, Integer> current: counts.entrySet()){
            values[current.getValue()].add(current.getKey());
         }

         int [] result = new int [k];
         int index = 0;

         for(int i = n -1; i >= 0; i--){
            List<Integer> current = values[i];
            for(Integer value: current){
                result[index] = value;
                index++;

                if(index == k){
                    return result;
                }
            }
         }
         return result;
    }
}
