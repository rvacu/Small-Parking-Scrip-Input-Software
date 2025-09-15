
#-------------------------------------------------------
# Parking Strategy!
#-------------------------------------------------------

def empty_or_full(parking_lane, capacity): 
    if not parking_lane:
        return 'empty'
    
    if capacity == len(parking_lane):
        return 'full'
    
    else:
        return 'neither'

def park_cars(parking_lane, capacity, cars_to_park): 

    #If the "cars_to_park" is empty, then it just returns the original list.
    if not cars_to_park: 
        return parking_lane
    
    #If the final list is going to be smaller than the "capacity"
    #then it will simply add all "cars_to_park" items to final list.
    elif len(parking_lane) + len(cars_to_park) < capacity:
        for park in cars_to_park:
            parking_lane.append(park)
            
        return parking_lane
    
    #Finally, if the final list is going to be bigger than the capacity. Then,
    #it will add items from "cars_to_park" to the final list only up 
    #to the "capacity."
    else:
        for park in cars_to_park:
            
            if len(parking_lane) < capacity:
                parking_lane.append(park)
            
            else:
                break #escapes the loop once "capacity" is reached.
        
        return parking_lane

def retrieve_cars(parking_lane, cars_to_retrieve): 
    
    #Creating a list, in which values that are not on "cars_to_retrieve"
    #will be added to.
    new_park_lane = []
    
    for car_check in parking_lane:
    
        #If the car is in the list of "cars_to_retrieve" it will not be added.
        if car_check in cars_to_retrieve:
            continue
            
        #If it is not in the list, then it will be added to the new list.    
        else:
            new_park_lane.append(car_check)
    
    return new_park_lane

def check_cars(parking_lane, cars_to_check): 
    listi = [] #Making a new list to compare at the end!
    
    #If the list of cars_to_check is empty, it 
    #automatically will return "True"
    if not cars_to_check:
        return True
    
    #This will add items from "parking_lane" that are also in 'cars_to_check"
    #into a new list called "listi." If not in there, then it will ignore and
    #go to the next one!
    for vehicle in parking_lane:
        if vehicle in cars_to_check:
            listi.append(vehicle)
        else:
            continue
    
    #If listi is the same as "cars_to_check" then it will return "True."
    if listi == cars_to_check:
        return True
        
    else:
        return False #Otherwise, it will return "False."
            


#-------------------------------------------------------
# Swapping Park
#-------------------------------------------------------

def swap_to_front(parking_lane, service_lane, car):
    
    
    move_list = [] #Initiation of the list to be returned.
    bubble = '' #Before Loop initialization.
    
    #In case the "bubble" was in service_lane and "car_pos" was in parking_lane
    #the following will run
    if car in parking_lane and bubble in service_lane:
        
        #we initialize some values, by filling them with the index location
        #in where they are.
        car_pos = parking_lane.index(car)
        bubble = service_lane.index(bubble)
        
        #This loop will run until car_pos is 0. Meaning once it's in front
        #of the line, it will exit the loop.
        while car_pos != 0: 
        
            #This is were we use the "bubble" to move around the 
            #cars and swap them. This loop will run until "bubble" is
            #on top of the list, meaning index 0.
            while bubble != 0: 
                bubble -= 1 #we are subtracting so it get to the smalller index
                move_list.append('L') #while we do that, we record the movement!
            
            #If "bubble" is on top of the list, then it will change lanes!
            #In order to know that "bubble" changed lanes, we create a variable-
            #that will only be used to represent "bubble" on another lane.
            if bubble == 0:
                move_list.append('O')#We record the change of lanes!
                bubble_copy = bubble #to represent lane change
                
                #Now in case "car_pos" is not at index 1, 
                #the following will run!
                if car_pos != 1:
                
                    #This makes sure that "bubble_copy" makes a full 
                    #run through,to the last index value in the currect 
                    #list where "bubble_copy" is
                    while bubble_copy != len(parking_lane) - 1:
                        bubble_copy += 1
                        move_list.append('H') #we record the movement!
                    
                    #Everytime "bubble_copy" makes a full runtrough of the list,
                    #"car_pos" get pushed closer and closer to the front by 1!
                    car_pos -= 1
                    
                    #Once "bubble_copy" gets to the end, we switch lanes!   
                    move_list.append('O')
                    
                    #Since we are switching to original lane, we comeback to-
                    #use original "bubble" variable, for more clarity.
                    bubble = bubble_copy
                    
                #if "car_pos" is in index 1, then we make "bubble_copy" switch
                #lanes with "car_pos" which in result brings the car to-
                #the front of its lane.
                else:
                    bubble_copy += 1
                    car_pos -= 1
                    move_list.append('H') #We record the movement.
        
        #Once "car_pos" is equal to 0, it returns the list with all the-
        #recorded movements trough each step!
        return move_list 
                
    #In case the "bubble" was in parking_lane and "car_pos" was in service_lane
    #the following will run!
    if car in service_lane and bubble in parking_lane:
        car_pos = service_lane.index(car)
        bubble = parking_lane.index(bubble)
        
        
        #This loop is the same as the one in the last if statement.
        #But it has some changes so it works perfectly!
        while car_pos != 0: 
            while bubble != 0:
                bubble -= 1
                move_list.append('L')
                        
            if bubble == 0:
                move_list.append('O')
                bubble_copy = bubble
                                
                if car_pos != 1:
                    
                    #Changed the parking_lane to service_lane so it matches-
                    #with the location of in which list "bubble" is!
                    while bubble_copy != len(service_lane) - 1:
                        bubble_copy += 1
                        move_list.append('H')
                                    
                    car_pos -= 1
                    move_list.append('O')
                                    
                    bubble = bubble_copy
                                
                else:
                    bubble_copy += 1
                    car_pos -= 1
                    move_list.append('H')
        
        return move_list