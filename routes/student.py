from fastapi import APIRouter,HTTPException,Path,Query,status
from model import Student,students

router=APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.get("/")
def root():
    return {"message":"welcome"}



@router.post("/",status_code=status.HTTP_201_CREATED)#decorator The decorator registers this function as an API endpoint for POST requests on the "/student" route
def student_data(std:Student):
    for student in students:
        if student.id==std.id:
            raise HTTPException(status_code=400,detail="Student with this ID already exists")
    students.append(std)
    return std
    



@router.get("/{id}")
def get_by_id(id:int=Path(...,description="Id of the student",example=1)):
    for std in students:
        if std.id==id:
            return std
    raise HTTPException(status_code=404,detail='student not found')

@router.put("/{id}")
def replace_data(id:int,Updated:Student):
    for index,std in enumerate(students):
        if std.id==id:
            Updated.id=id
            students[index]=Updated
            return Updated
           
        
    raise HTTPException(status_code=404,detail='id not found')

@router.patch("/{id}")
def update_course(id:int,updated_course:str):
    for std in students:
        if std.id==id:
            std.course=updated_course
            return std
    raise HTTPException(status_code=404,detail="id not found")    


@router.delete("/{id}")
def pop_data(id:int):
    for index,std in enumerate(students):
        if std.id==id:
            delete=students.pop(index)
            return {"message":"Student deleted successfully",
                    "deleted student":delete
            }
    
    raise HTTPException(status_code=404,detail="id not found")


@router.get("/all")
def get_all_data_based_on_the_marks(page:int =Query(1,ge=1,description="page number"),
                                    limit:int=Query(5,ge=1,le=100,description="Items per page"),
                                    sort:str=Query("marks",description="sorted on the bases of marks"),
                                    order_by:str=Query("asc",description='sort in ascending or descending order'),example='desc'):
    valid_field=['marks']
    if sort not in valid_field:
        raise HTTPException(status_code=404,detail="not valid field")
    
    if order_by not in ['asc','desc']:
        raise HTTPException(status_code=404,detail='order should be mention in example')
    
    if order_by=='desc':
       sort_order=True
    else:
        sort_order=False   
    sorted_data=sorted(students,key=lambda x:getattr(x,sort,0),reverse=sort_order)
    #pagination 
    start=(page-1)*limit
    end=start+limit
    return sorted_data[start:end]

    


