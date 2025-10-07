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
               
arr=[20,14,9,8,21,6,5]
heapobject=HeapOperations()
heapobject.build_heap(arr)
heapobject.insert(heap,12) 
print(heap)      
       
       
       
    