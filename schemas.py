from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    height_cm: Optional[float]=None
    target_calories: Optional[int]=None
    diet_type: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    height_cm: Optional[float]=None
    target_calories: Optional[int]=None
    diet_type: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    name: Optional[str]=None
    barcode: Optional[str]=None
    serving_size_g: Optional[float]=None
    calories: Optional[int]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    is_custom: Optional[int]=None


class ReadFoodItems(BaseModel):
    name: Optional[str]=None
    barcode: Optional[str]=None
    serving_size_g: Optional[float]=None
    calories: Optional[int]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    is_custom: Optional[int]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    prep_time_minutes: Optional[int]=None
    is_public: Optional[int]=None
    created_at: Optional[Any]=None


class ReadRecipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    prep_time_minutes: Optional[int]=None
    is_public: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class RecipeIngredients(BaseModel):
    recipe_id: int
    food_item_id: int
    quantity: Optional[float]=None
    unit: Optional[str]=None


class ReadRecipeIngredients(BaseModel):
    recipe_id: int
    food_item_id: int
    quantity: Optional[float]=None
    unit: Optional[str]=None
    class Config:
        from_attributes = True


class FoodEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity: Optional[float]=None
    unit: Optional[str]=None
    logged_at: Optional[Any]=None
    date: Optional[datetime.date]=None


class ReadFoodEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity: Optional[float]=None
    unit: Optional[str]=None
    logged_at: Optional[Any]=None
    date: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[int]=None
    date: Optional[datetime.date]=None
    is_generated: Optional[int]=None
    total_calories_planned: Optional[int]=None
    plan_source: Optional[str]=None
    created_at: Optional[Any]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[int]=None
    date: Optional[datetime.date]=None
    is_generated: Optional[int]=None
    total_calories_planned: Optional[int]=None
    plan_source: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class MealPlanItems(BaseModel):
    meal_plan_id: Optional[int]=None
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity: Optional[float]=None
    unit: Optional[str]=None


class ReadMealPlanItems(BaseModel):
    meal_plan_id: Optional[int]=None
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity: Optional[float]=None
    unit: Optional[str]=None
    class Config:
        from_attributes = True


class ProgressMetrics(BaseModel):
    user_id: Optional[int]=None
    logged_date: Optional[datetime.date]=None
    weight_kg: Optional[float]=None
    water_ml: Optional[int]=None
    body_fat_percent: Optional[float]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None


class ReadProgressMetrics(BaseModel):
    user_id: Optional[int]=None
    logged_date: Optional[datetime.date]=None
    weight_kg: Optional[float]=None
    water_ml: Optional[int]=None
    body_fat_percent: Optional[float]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PutRecipeIngredientsRecipeId(BaseModel):
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    quantity: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlanItemsId(BaseModel):
    id: Optional[int]=None
    meal_plan_id: Optional[int]=None
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity: Optional[Any]=None
    unit: Optional[str]=None
    logged_at: Optional[str]=None
    date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutFoodEntriesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity: Optional[Any]=None
    unit: Optional[str]=None
    logged_at: Optional[str]=None
    date: Optional[Any]=None

    class Config:
        from_attributes = True



class PostFoodItems(BaseModel):
    name: Optional[str]=None
    barcode: Optional[str]=None
    serving_size_g: Optional[Any]=None
    calories: Optional[int]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    is_custom: Optional[int]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    barcode: Optional[str]=None
    serving_size_g: Optional[Any]=None
    calories: Optional[int]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    is_custom: Optional[int]=None

    class Config:
        from_attributes = True



class PostProgressMetrics(BaseModel):
    user_id: Optional[int]=None
    logged_date: Optional[Any]=None
    weight_kg: Optional[Any]=None
    water_ml: Optional[int]=None
    body_fat_percent: Optional[Any]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    prep_time_minutes: Optional[int]=None
    is_public: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    prep_time_minutes: Optional[int]=None
    is_public: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    height_cm: Optional[Any]=None
    target_calories: Optional[int]=None
    diet_type: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealPlans(BaseModel):
    user_id: Optional[int]=None
    date: Optional[Any]=None
    is_generated: Optional[int]=None
    total_calories_planned: Optional[int]=None
    plan_source: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    date: Optional[Any]=None
    is_generated: Optional[int]=None
    total_calories_planned: Optional[int]=None
    plan_source: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealPlanItems(BaseModel):
    meal_plan_id: Optional[int]=None
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipeIngredients(BaseModel):
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    quantity: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    height_cm: Optional[Any]=None
    target_calories: Optional[int]=None
    diet_type: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProgressMetricsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    logged_date: Optional[Any]=None
    weight_kg: Optional[Any]=None
    water_ml: Optional[int]=None
    body_fat_percent: Optional[Any]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for get_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetMealPlanItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plan_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProgressMetricsIdQueryParams(BaseModel):
    """Query parameter validation for get_progress_metrics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProgressMetricsIdQueryParams(BaseModel):
    """Query parameter validation for delete_progress_metrics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlanItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plan_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_food_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
