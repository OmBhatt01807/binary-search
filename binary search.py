#binary search

def binarysearch(arr,l,r,key):
  mid=(l+r)//2
  if(r>=l):
    if(key==arr[mid]):
      return mid
    elif(key<arr[mid]):
      return binarysearch(arr,l,mid-1,key)
    else:
      return binarysearch(arr,mid+1,r, key)
  else:
    return-1

arr=[1,3,5,7,9,11,13,15]
key=11 #if placing 10 or 12 it shows -1
l=0
r=len(arr)-1
print(binarysearch(arr,l,r,key))
