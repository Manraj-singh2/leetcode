// The API isBadVersion is defined for you.
// bool isBadVersion(int version);

class Solution {
public:
    int firstBadVersion(int n) {
        
        if (n == 1 || n ==0) return n;
        
        int high = n;
        int low = 1;
        int mid = 0;
        
        while( low < high){
            mid = low + (high - low)/2;

            if(isBadVersion(mid)){
                high = mid;
            }else{
                low = mid +1;
            }

        }

        return low;

    }
};