#towers of hanoi
# def towers_of_hanoi(n, source, auxiliary, destination):
#     if n == 1:
#         print(f"Move disk 1 from {source} to {destination}")
#         return
#     towers_of_hanoi(n - 1, source, destination, auxiliary)
#     print(f"Move disk {n} from {source} to {destination}")
#     towers_of_hanoi(n - 1, auxiliary, source, destination)
# n =  4 # Number of disks
# towers_of_hanoi(n, 'A', 'B', 'C')


def hanoi(x):
    if x==1:
        return 1
    else:
        return 2*hanoi(x-1)+1
x=int(input("enter the number of disk="))
print("number of steps will be:",hanoi(x))    