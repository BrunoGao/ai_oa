<template>
  <BaseChart :option="chartOption" :height="height" />
</template>

<script setup>
import { computed } from 'vue'
import BaseChart from './BaseChart.vue'

const props = defineProps({
  height: {
    type: String,
    default: '320px'
  }
})

const chartOption = computed(() => ({
  tooltip: {
    trigger: 'item',
    backgroundColor: 'rgba(255, 255, 255, 0.95)',
    borderColor: '#e5e7eb',
    borderWidth: 1,
    textStyle: {
      color: '#374151'
    }
  },
  legend: {
    bottom: '5%',
    left: 'center',
    textStyle: {
      color: '#6b7280'
    }
  },
  series: [
    {
      name: 'Employees by Role',
      type: 'pie',
      radius: ['40%', '70%'],
      avoidLabelOverlap: false,
      itemStyle: {
        borderRadius: 10,
        borderColor: '#fff',
        borderWidth: 2
      },
      label: {
        show: false,
        position: 'center'
      },
      emphasis: {
        label: {
          show: true,
          fontSize: 20,
          fontWeight: 'bold',
          color: '#1f2937'
        }
      },
      labelLine: {
        show: false
      },
      data: [
        {
          value: 25,
          name: 'Engineers',
          itemStyle: { color: '#6366F1' }
        },
        {
          value: 12,
          name: 'Designers',
          itemStyle: { color: '#F97316' }
        },
        {
          value: 18,
          name: 'Product',
          itemStyle: { color: '#22C55E' }
        },
        {
          value: 10,
          name: 'QA',
          itemStyle: { color: '#8B5CF6' }
        },
        {
          value: 8,
          name: 'DevOps',
          itemStyle: { color: '#EC4899' }
        }
      ]
    }
  ]
}))
</script>
