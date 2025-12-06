#include <bits/stdc++.h>

using namespace std;

int partition(vector<int> &arr, int l, int r)
{
    if (r - 1 <= l)
        return -1;

    int p = arr[l];
    int index = l;
    for (int i = l + 1; i < r; i++)
    {
        if (arr[i] < p)
        {
            index++; // !!!!
            swap(arr[i], arr[index]);
        }
    }
    swap(arr[l], arr[index]);

    return index;
}

int main()
{
    vector<int> arr = {3, 5, 2, 1, 4, 6};

    queue<pair<int, int>> q;

    q.push({0, (int)arr.size()});

    while (!q.empty())
    {
        auto [l, r] = q.front();
        q.pop();

        int p = partition(arr, l, r);

        if (p != -1)
        {
            q.push({l, p});
            q.push({p + 1, r});
        }
    }

    for (auto x : arr)
    {
        cout << x << " ";
    }
    cout << endl;
}

/*
 1 2 3 4 5


*/