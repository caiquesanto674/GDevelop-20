/**
 * GDevelop - Memory Behavior Extension
 * Copyright (c) 2023 Jules
 * This project is released under the MIT License.
 */
#include "MemoryBehavior.h"

#include <map>

#include "GDCore/CommonTools.h"
#include "GDCore/Project/PropertyDescriptor.h"
#include "GDCore/Serialization/SerializerElement.h"
#include "GDCore/Tools/Localization.h"

void MemoryBehavior::InitializeContent(gd::SerializerElement& content) {
}

std::map<gd::String, gd::PropertyDescriptor> MemoryBehavior::GetProperties(
    const gd::SerializerElement& behaviorContent) const {
  std::map<gd::String, gd::PropertyDescriptor> properties;
  return properties;
}

bool MemoryBehavior::UpdateProperty(gd::SerializerElement& behaviorContent,
                                      const gd::String& name,
                                      const gd::String& value) {
  return false;
}
