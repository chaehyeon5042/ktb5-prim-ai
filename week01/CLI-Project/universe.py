class Universe:
    def __init__ (self):
        self.data = { #world페이지의 속성들
                "world": {
                    "info" :{
                        "name" : "", "genre" : "", "era" : "", "background" : ""},
                    "description" : ""
                            },
                    

                "character": { #chracter 페이지의 속성들
                     "info" :{
                          "name" : "", "age" : "", "gender" : "", "job" : ""
                     },
                     "description" : ""
                },

                "area": { #area 페이지의 속성들
                        "info" :{
                              "name" : "", "location" : "", "environment" : ""
                        },
                         "description" : ""
                },

                  "rule": { #rule 페이지의 속성들
                    "info" :{
                          "name" : "", "effect" : "", "limit" : "", "condition" : ""
                        },
                     "description" : ""
                 },

                 "item": { #item 페이지의 속성들
                    "info" :{
                          "name" : "", "grade" : "", "kind" : "", "effect" : ""
                        },
                     "description" : ""
                 }

     }