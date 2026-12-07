class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        List<List<String>> result = new ArrayList<>();
        Map<String, List<String>> groups = new HashMap<>();

        for(String current: strs){
            char [] sortedCurrent = current.toCharArray();

            Arrays.sort(sortedCurrent);
            String sortedCurrentSorted = new String(sortedCurrent);

            if(!groups.containsKey(sortedCurrentSorted)){
                groups.put(sortedCurrentSorted, new ArrayList<>());
            }

            groups.get(sortedCurrentSorted).add(current);
        }

        result.addAll(groups.values());

        return result;
    }
}
