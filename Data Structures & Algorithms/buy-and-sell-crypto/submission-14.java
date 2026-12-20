class Solution {
    public int maxProfit(int[] prices) {
        int buy = 0;
        int sell = 1;
        int maxProfit = 0;

        while(sell < prices.length){
            int currentProfit = prices[sell] - prices[buy];

            maxProfit = Math.max(maxProfit, currentProfit);

            if(currentProfit > 0){
                sell++;
            }else {
                buy = sell;
                sell++;
            }
        }

        return maxProfit;
    }
}
