class Solution {

    public String encode(List<String> strs) {
        StringBuilder result = new StringBuilder();

        for(String current: strs){
            result.append(current.length()).append("#").append(current);
        }

        return result.toString();
    }

    public List<String> decode(String str) {
        List<String> result = new ArrayList<>();

        for(int i = 0; i < str.length(); i++){
            int j = i;
            StringBuilder n = new StringBuilder();
            while(str.charAt(j) != '#'){
                n.append(str.charAt(j));
                j++;
            }

            int currentLength = Integer.parseInt(n.toString());
            i = j + 1;
            j = i + currentLength;

            result.add(str.substring(i, j));

            i = j - 1;

        }

        return result;
    }
}
