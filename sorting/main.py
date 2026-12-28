class learnsort:

    def selection_sort(self, arr):
        for i in range(len(arr)):
            minI= i
            for j in range(i+1, len(arr)):
                if arr[j] < arr[minI]:
                    minI = j

            arr[i], arr[minI] = arr[minI], arr[i]

        return arr

    def bubble_Sort(self, arr):
        for i in range(len(arr) - 1):
            for j in range(len(arr) - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j+1] = arr[j+ 1], arr[j]

        return arr

    def insertion_Sort(self, arr):
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1

            while j>=0 and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1

            arr[j+1] = key 

        return arr


             



sol = learnsort()

arr = [8, 3, 1, 7, 0, 10, 2]
#sol.selection_sort(arr)
#sol.bubble_Sort(arr)
sol.quick_sort(arr, 0, len(arr)- 1)
print(arr)