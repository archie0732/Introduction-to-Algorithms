"""
8. Under what circumstances, when a searching operation is needed, would Sequential Search (Algorithm 1.1) not be appropriate?


ans: 當資料量很大，或是需要多次搜尋的情況下，不適合使用順序搜尋，因為順序搜尋的時間複雜度是 O(n)，在大量資料或頻繁搜尋時效率較低。

9. Give a practical example in which you would not use Exchange Sort (Algorithm 1.3) to do a sorting task.

ans: 當需要排序大量資料或對排序效率有較高要求時，不適合使用交換排序，因為交換排序的時間複雜度是 O(n^2)，在大資料集上效率較低。此時可以考慮使用更高效的排序演算法，如快速排序或合併排序，這些演算法的平均時間複雜度為 O(n log n)。
"""
