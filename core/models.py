from django.db import models


class Slider(models.Model):
    created_at = models.DateTimeField()
    title = models.CharField(max_length = 100)
    image = models.ImageField()



class Product(models.Model):
    title = models.CharField(max_length = 100)
    price = models.DecimalField(decimal_places=2, max_digits = 10)
    cover_image = models.ImageField()
    storage = models.CharField(max_length = 100)
    ram = models.CharField(max_length = 100)
    cpu = models.CharField(max_length = 100)
    camera = models.CharField(max_length = 100)
    os = models.CharField(max_length=100)
    color = models.CharField(max_length = 100)
    display_type = models.CharField(max_length = 100)
    battery = models.CharField(max_length = 100)
    gpu = models.CharField(max_length = 100)
    ip_rating = models.CharField(max_length = 100)
    network = models.CharField(max_length = 100)
    category = models.ForeignKey('Category', on_delete=models.CASCADE,related_name="products")
    brand = models.ForeignKey('Brand', on_delete=models.CASCADE,related_name="products")
    discount_price = models.DecimalField(decimal_places=2 , max_digits=10,null=True,blank=True)
    

    def __str__(self):
        return self.title


class Brand(models.Model):
    title = models.CharField(max_length = 100)
    logo = models.ImageField()


    def __str__(self):
        return self.title


class Image(models.Model):
    file = models.ImageField()
    created_at = models.DateTimeField()
    products = models.ForeignKey('Product',on_delete=models.CASCADE,related_name="images")


    def __str__(self):
        return f"{self.id}"

class Favourite_product(models.Model):
    products = models.ManyToManyField('Product',related_name="favourite_products",null=True,blank=True)
    # user = models.ForeignKey('User',on_delete=models.CASCADE)


    class Meta:
        verbose_name="Favourite Product"
        verbose_name_plural="Favourite Products"

class Cart(models.Model):
    # user = models.ForeignKey('User',on_delete=models.CASCADE)
    products = models.ManyToManyField('Product',related_name="carts",null=True,blank=True)
    total_price = models.IntegerField()  

    def __str__(self):
        return f"{self.id}"




class Comment(models.Model):
    text = models.CharField(max_length = 100)
    products = models.ForeignKey('Product',on_delete=models.CASCADE,related_name="comments")
    # user = models.ForeignKey('User',on_delete=models.CASCADE)
    rating = models.IntegerField()
    created_at = models.DateTimeField()
    
    def __str__(self):
        return self.text
 

class Order(models.Model):
    cart = models.ForeignKey('Cart',on_delete=models.CASCADE,related_name="orders")
    total_payment = models.DecimalField(decimal_places=2, max_digits = 2)
    payment_type = models.CharField(max_length = 100)
    location = models.IntegerField()
    # user = models.ForeignKey('User',on_delete=models.CASCADE)
 

class Promocode(models.Model):
    code = models.CharField(max_length = 100)
    expire_date = models.IntegerField()
    discount_percentage = models.IntegerField()

    def __str__(self):
        return self.code

class Category(models.Model):
    title  = models.CharField(max_length=100)


    def __str__(self):
        return self.title