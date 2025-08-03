from rest_framework import serializers
from .models import CarListData,showroomListData

# alphnumeric check krne k liye function chessiNumber m jo pass kiye h
# def alphanumeric(value):
#     if not str(value).isalnum():
#         raise serializers.ValidationError("Only alphanumeric character is allowed.")

#****************************************using serializers.Serializer**************************************************
#class CarSerializer(serializers.Serializer):
    # id = serializers.IntegerField(read_only = True)
    # name = serializers.CharField()
    # description = serializers.CharField()
    # active = serializers.BooleanField(read_only = True)
    # chessiNumber = serializers.CharField(validators = [alphanumeric])
    # price = serializers.DecimalField(max_digits=9,decimal_places=2)

    # def create(self, validated_data):
    #     return CarListData.objects.create(**validated_data)  # validated_data - isme check krega ki jo data bhej rhe h validated h ki nhi fir us data s object ko create kr dega
    
    # def update(self, instance, validated_data):
    #     instance.name = validated_data.get('name',instance.name)
    #     # where -   instance - isme old value hogi
    #     #           validated_data - isme jo update krenge v validated_data m aayega
    #     #           instance_name - isme phle se jo data h uska name
    #     #           validated_data.get('name',instance.name) - isme jo new data aaya h
    #     instance.description = validated_data.get('description',instance.description)
    #     # isme bhi same vase hi process h
    #     instance.active = validated_data.get('active',instance.active)
    #     instance.chessiNumber = validated_data.get('chessiNumber'.instance.chessiNumber)
    #     instance.prince = validated_data.get('price'.instance.price)
    #     instance.save()
    #     return instance

# 3 type k validation hote h
    #   1.  field_level_validation -> man lijiye hm chahte ki car ki price 25k s km nhi hona chahiye uske liye us price pr validation lagyenge

    # def validate_price(self, value):  # value me us car ki price h agr name pass kiye hote to value m uska nam aata
    #     if value <= 20000.00:
    #         raise serializers.ValidationError("Price must be grater than 20000.00")       # ye exception generate krega
    #     return value
    
    # #   2.  object_level_validation    - hm chahte h ki name or description same same n ho jo is project ki bat ho rhi
    # def validate(self, data):
    #     if data['name'] ==  data['description']:
    #         raise serializers.ValidationError("Name and Description must be diffrent.")
    #     return data

    # #   3.  validators - m chahta ki jo hmara chessinuber h v alpha numeric aaye        

#<--------------------------------------Using Model Serializer---------------------------------->
# for showroom 
class showroomListSerializer(serializers.ModelSerializer):
    class Meta:
        model = showroomListData
        fields = '__all__'


# for car model
class CarSerializer(serializers.ModelSerializer):
    discounted_price = serializers.SerializerMethodField()   #    discount dena price k base pr uske liye a new var bna diya
    class Meta:
        model = CarListData
        #field = ['name','description','active','chessiNumber','price']    # specific field apporach
        fields = '__all__'  # all field apporach
        #exclude = ['name']     # isse hmari sari field aayegi sirf name nhi aayegi

    #for discout
    def get_discounted_price(self,object):     # isme object - isme model ki info hogi
        discountPrice = object.price - 78954
        return discountPrice
    
    
    # 3 type k validation hote h
    #   1.  field_level_validation -> man lijiye hm chahte ki car ki price 25k s km nhi hona chahiye uske liye us price pr validation lagyenge
    def validate_price(self, value):  # value me us car ki price h agr name pass kiye hote to value m uska nam aata
        if value <= 20000.00:
            raise serializers.ValidationError("Price must be grater than 20000.00")       # ye exception generate krega
        return value
    
    #   2.  object_level_validation    - hm chahte h ki name or description same same n ho jo is project ki bat ho rhi
    def validate(self, data):
        if data['name'] ==  data['description']:
            raise serializers.ValidationError("Name and Description must be diffrent.")
        return data

    #   3.  validators - m chahta ki jo hmara chessinuber h v alpha numeric aaye    



    