heap=[]

class HeapOperations:
   def build_heap(self,arr):
       global heap
       for key in arr:
           self.insert(heap,key)
       return heap
   
   def insert(self,heap,key):
       heap.append(key)
       i=len(heap)-1
       while i>0:
           parent=(i-1)//2
           if heap[i]>heap[parent]:
               heap[i],heap[parent]=heap[parent],heap[i]
               i=parent
           else:
               break
   def delete(self,heap):
       if not heap:
           return None
       if len(heap)==1:
           return heap.pop()
       max_val=heap[0]
       heap[0]=heap.pop()
       i=0
       while True:
           left=2*i+1
           right=2*i+2
           parent=i
           if left<len(heap) and heap[left]>heap[parent]:
               parent=left
           if right<len(heap) and heap[right]>heap[parent]:
               parent=right
           if parent!=i:
               heap[i],heap[parent]=heap[parent],heap[i]
               i=parent
           else:
               break
       return max_val
               
arr=[20,14,9,8,21,6,5]
heapobject=HeapOperations()
heapobject.build_heap(arr)
heapobject.insert(heap,12)
print("Before Deletion!!")
print(heap)
heapobject.delete(heap) 
print("After Deletion!!")
print(heap)      
       
       
       
    