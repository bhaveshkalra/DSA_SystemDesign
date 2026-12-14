/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public:
    ListNode* lastOdd;
    //Problem: 1->2->3->4->5->6->7->8->9->10->null => [1,3,5,7,9,2,6,10,4,8]

    ListNode* recurOddEven(ListNode* head) {
        if (head == nullptr || head->next == nullptr) return head;

        ListNode* odd = head;
        ListNode* even = head->next;
        if (odd) lastOdd = odd;
        //cout<<"odd:"<<odd->val<<",even:"<<even->val<<endl;
        ListNode* dummy = even;

        while (odd->next && even->next) {
            odd->next = even->next;
            odd = odd->next;
            if (odd) lastOdd = odd;
            even->next = odd->next;
            even = even->next;
        }
        return dummy;
    }

    ListNode* oddEvenList(ListNode* head) {
        if (head == nullptr || head->next == nullptr) return head;

        ListNode* odd = head;
        ListNode* even = head->next;
        ListNode* dummy = odd;

        dummy = recurOddEven(dummy);/*returns next even list*/
        lastOdd->next = dummy;
        
        /*while (dummy->next) {
            cout<<dummy->val<<endl;
            dummy = recurOddEven(dummy);//returns next even list
            lastOdd->next = dummy;
        }*/
        return head;
    }
};