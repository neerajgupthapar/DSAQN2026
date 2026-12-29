class Solution {
public:
    vector<int> shuffle(vector<int>& arr, int n) {
        vector <int > ans;
        int i=0 ; 
        int j =n;
        while(i< j && j< arr.size()){
            ans.push_back(arr[i]);
            ans.push_back(arr[j]);
            i++;
            j++;
        }
        return ans;
    }
};